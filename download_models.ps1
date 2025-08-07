# SadTalker 模型下載腳本 (PowerShell)

Write-Host "開始下載 SadTalker 模型檔案..." -ForegroundColor Green

# 建立目錄
New-Item -ItemType Directory -Force -Path "checkpoints"
New-Item -ItemType Directory -Force -Path "gfpgan/weights"

$models = @(
    @{
        Url = "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/mapping_00229-model.pth.tar"
        Path = "checkpoints/mapping_00229-model.pth.tar"
        Name = "Mapping Model 229"
    },
    @{
        Url = "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/SadTalker_V0.0.2_256.safetensors"
        Path = "checkpoints/SadTalker_V0.0.2_256.safetensors"
        Name = "SadTalker 256px Model"
    },
    @{
        Url = "https://github.com/xinntao/facexlib/releases/download/v0.1.0/alignment_WFLW_4HG.pth"
        Path = "gfpgan/weights/alignment_WFLW_4HG.pth"
        Name = "Face Alignment Model"
    },
    @{
        Url = "https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth"
        Path = "gfpgan/weights/detection_Resnet50_Final.pth"
        Name = "Face Detection Model"
    },
    @{
        Url = "https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth"
        Path = "gfpgan/weights/GFPGANv1.4.pth"
        Name = "GFPGAN Enhancement Model"
    },
    @{
        Url = "https://github.com/xinntao/facexlib/releases/download/v0.2.2/parsing_parsenet.pth"
        Path = "gfpgan/weights/parsing_parsenet.pth"
        Name = "Face Parsing Model"
    }
)

foreach ($model in $models) {
    if (-not (Test-Path $model.Path)) {
        Write-Host "下載 $($model.Name)..." -ForegroundColor Yellow
        try {
            Invoke-WebRequest -Uri $model.Url -OutFile $model.Path -UseBasicParsing
            Write-Host "✅ $($model.Name) 下載完成" -ForegroundColor Green
        }
        catch {
            Write-Host "❌ $($model.Name) 下載失敗: $($_.Exception.Message)" -ForegroundColor Red
        }
    }
    else {
        Write-Host "✅ $($model.Name) 已存在" -ForegroundColor Green
    }
}

Write-Host "`n檢查下載結果:" -ForegroundColor Cyan
Get-ChildItem checkpoints | Select-Object Name, Length, LastWriteTime | Format-Table
Get-ChildItem gfpgan/weights | Select-Object Name, Length, LastWriteTime | Format-Table

Write-Host "模型下載完成！" -ForegroundColor Green 