// Azure Container Apps infrastructure for the digital twin.
//
//   azd up        create the resources and deploy the application
//   azd down      delete everything again
//
// The image has to be in a container registry that Azure Container Apps can
// pull from. Point containerImage at your own registry, and supply the
// registry credentials when the registry is private.

@description('The name of the container application.')
param appName string = 'llm-twin'

@description('The name of the container application environment.')
param environmentName string = 'llm-twin-env'

@description('The container image to deploy.')
param containerImage string = 'llmtwin.azurecr.io/llm-twin:latest'

@description('The container registry server that holds the image.')
param registryServer string = 'llmtwin.azurecr.io'

@description('The registry user name. Leave empty for a public image.')
@secure()
param registryUsername string = ''

@description('The registry password. Leave empty for a public image.')
@secure()
param registryPassword string = ''

@description('The port the container listens on.')
param targetPort int = 8501

@description('Whether the application is reachable from the internet.')
param external bool = true

resource environment 'Microsoft.App/managedEnvironments@2023-05-01' = {
  name: environmentName
  location: resourceGroup().location
  properties: {
    workloadProfiles: [
      {
        name: 'default'
        workloadProfileName: 'default'
      }
    ]
  }
}

resource application 'Microsoft.App/containerApps@2023-05-01' = {
  name: appName
  location: resourceGroup().location
  properties: {
    managedEnvironmentId: environment.id
    configuration: {
      active: true
      ingress: {
        external: external
        targetPort: targetPort
        transport: 'auto'
      }
    }
    template: {
      containers: [
        {
          name: 'app'
          image: containerImage
          env: [
            {
              name: 'APP_MODE'
              value: 'app'
            }
            {
              name: 'APP_PATH'
              value: 'apps/digital_twin_app.py'
            }
            {
              name: 'PORT'
              value: '8501'
            }
          ]
          resources: {
            cpu: 0.5
            memory: '512Mi'
          }
          probes: [
            {
              type: 'Liveness'
              httpGet: {
                path: '/_stcore/health'
                port: targetPort
              }
              initialDelaySeconds: 20
              periodSeconds: 30
              failureThreshold: 3
            }
          ]
        }
      ]
      registries: [
        {
          server: registryServer
          username: registryUsername
          password: registryPassword
        }
      ]
    }
  }
}

output AZURE_CONTAINER_APP_NAME string = application.name
output AZURE_CONTAINER_APP_ENDPOINT string = 'https://' + application.properties.configuration.ingress.fqdn
output url string = 'https://' + application.properties.configuration.ingress.fqdn
