### FoundationModels

https://cloud.ru/docs/foundation-models/ug/topics/quickstart


### Install VisualStudioCode, KiloCode

### Install Cloud.ru ContainerApps MCP 
https://github.com/Nick1994209/cloudru-containerapps-mcp

go install github.com/Nick1994209/cloudru-containerapps-mcp/cmd/cloudru-containerapps-mcp@latest

{
  "mcpServers": {
    "cloudru-containerapps-mcp": {
      "command": "cloudru-containerapps-mcp",
      "args": [],
      "env": {
        "CLOUDRU_KEY_ID": "b9c80f7896229baeae7fd7e17a2ec9e3",
        "CLOUDRU_KEY_SECRET": "5cc2d4ed077b3e2f8a12cea9ea74e610",
        "CLOUDRU_PROJECT_ID": "b4921fbb-14c8-402f-87bf-817f8726b30c",
      },
      "alwaysAllow": [
        "cloudru_containerapps_description",
        "cloudru_get_containerapp",
        "cloudru_get_list_containerapps",
        "cloudru_start_containerapp",
        "cloudru_get_list_docker_registries"
      ],
      "timeout": 900,
      "disabledTools": []
    }
  }
}