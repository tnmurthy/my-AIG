$agentsJson = Get-Content "C:\tt-ai-stack\01_projects\my-AIG\agents.json" -Raw | ConvertFrom-Json

$ceo = $agentsJson | Where-Object { $_.id -eq 'b7238691-b74f-4cd8-8066-b1a69b15299b' }
$cto = $agentsJson | Where-Object { $_.id -eq '6ed380eb-9d6e-4fcf-8baa-cac229b990e8' }
$qa = $agentsJson | Where-Object { $_.id -eq '05301bf4-f046-4662-be8e-b53294212b5a' }

# CEO Update
$ceo.adapterType = 'openclaw_gateway'
$ceo.adapterConfig.url = 'ws://localhost:8080'

$ceoPayload = @{
    adapterType = $ceo.adapterType
    adapterConfig = $ceo.adapterConfig
} | ConvertTo-Json -Depth 10
Invoke-RestMethod -Uri "http://localhost:3100/api/agents/$($ceo.id)" -Method PATCH -Headers @{"Content-Type"="application/json"} -Body $ceoPayload

# CTO Update
$cto.adapterConfig.model = 'nous-hermes2:latest'

$ctoPayload = @{
    adapterConfig = $cto.adapterConfig
} | ConvertTo-Json -Depth 10
Invoke-RestMethod -Uri "http://localhost:3100/api/agents/$($cto.id)" -Method PATCH -Headers @{"Content-Type"="application/json"} -Body $ctoPayload

# QA Lead Update
$qa.adapterConfig.model = 'nous-hermes2:latest'

$qaPayload = @{
    adapterConfig = $qa.adapterConfig
} | ConvertTo-Json -Depth 10
Invoke-RestMethod -Uri "http://localhost:3100/api/agents/$($qa.id)" -Method PATCH -Headers @{"Content-Type"="application/json"} -Body $qaPayload

Write-Host "Updated CEO, CTO, and QA Lead successfully."
