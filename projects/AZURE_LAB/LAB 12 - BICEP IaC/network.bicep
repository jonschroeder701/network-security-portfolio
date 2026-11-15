// Day 12: Isolated practice VNet and NSG, reconstructed from the supplied guide.
// This does not deploy the core hub-and-spoke environment.
param location string = resourceGroup().location
param prefix string = 'practice'
param workloadCidr string = '10.80.1.0/24'

resource nsg 'Microsoft.Network/networkSecurityGroups@2024-05-01' = {
  name: '${prefix}-nsg'
  location: location
  tags: {
    purpose: 'azure-learning'
  }
  properties: {
    securityRules: [
      {
        name: 'AllowInternalWeb'
        properties: {
          priority: 200
          access: 'Allow'
          direction: 'Inbound'
          protocol: 'Tcp'
          sourceAddressPrefix: '10.80.0.0/16'
          sourcePortRange: '*'
          destinationAddressPrefix: workloadCidr
          destinationPortRange: '8080'
        }
      }
    ]
  }
}

resource vnet 'Microsoft.Network/virtualNetworks@2024-05-01' = {
  name: '${prefix}-vnet'
  location: location
  tags: {
    purpose: 'azure-learning'
  }
  properties: {
    addressSpace: {
      addressPrefixes: [
        '10.80.0.0/16'
      ]
    }
    subnets: [
      {
        name: 'snet-workload'
        properties: {
          addressPrefix: workloadCidr
          defaultOutboundAccess: false
          networkSecurityGroup: {
            id: nsg.id
          }
        }
      }
    ]
  }
}

output vnetId string = vnet.id
output nsgId string = nsg.id
