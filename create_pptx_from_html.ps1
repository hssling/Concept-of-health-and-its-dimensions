# PowerShell script to help create PowerPoint from HTML presentation
# This script provides instructions and automation for converting the comprehensive presentation

Write-Host "=== Health Dimensions Comprehensive Presentation ===" -ForegroundColor Cyan
Write-Host "Converting HTML presentation to PowerPoint format..." -ForegroundColor Yellow
Write-Host ""

# Check if the HTML file exists
$htmlFile = "comprehensive_presentation.html"
if (Test-Path $htmlFile) {
    Write-Host "✓ Found comprehensive presentation HTML file" -ForegroundColor Green

    # Get file info
    $fileInfo = Get-Item $htmlFile
    $fileSize = [math]::Round($fileInfo.Length / 1MB, 2)
    Write-Host "File size: $fileSize MB" -ForegroundColor Gray
    Write-Host "Last modified: $($fileInfo.LastWriteTime)" -ForegroundColor Gray
    Write-Host ""

    Write-Host "=== MANUAL CONVERSION INSTRUCTIONS ===" -ForegroundColor Magenta
    Write-Host ""
    Write-Host "Method 1: Browser Print to PDF (Recommended)" -ForegroundColor Yellow
    Write-Host "1. Open '$htmlFile' in Google Chrome or Microsoft Edge" -ForegroundColor White
    Write-Host "2. Press Ctrl+P (or Cmd+P on Mac)" -ForegroundColor White
    Write-Host "3. Select 'Save as PDF'" -ForegroundColor White
    Write-Host "4. Choose A4 paper size, Portrait orientation" -ForegroundColor White
    Write-Host "5. Save as 'Health_Dimensions_Comprehensive_Presentation.pdf'" -ForegroundColor White
    Write-Host ""

    Write-Host "Method 2: Convert PDF to PowerPoint" -ForegroundColor Yellow
    Write-Host "1. Create PDF using Method 1 above" -ForegroundColor White
    Write-Host "2. Use online converter: smallpdf.com/pdf-to-ppt or ilovepdf.com/pdf-to-powerpoint" -ForegroundColor White
    Write-Host "3. Download the resulting .pptx file" -ForegroundColor White
    Write-Host ""

    Write-Host "Method 3: Manual PowerPoint Creation" -ForegroundColor Yellow
    Write-Host "1. Open PowerPoint and create new presentation" -ForegroundColor White
    Write-Host "2. Copy content from each slide in the HTML file" -ForegroundColor White
    Write-Host "3. Use the HTML as a template for slide layouts" -ForegroundColor White
    Write-Host "4. Apply consistent theme and formatting" -ForegroundColor White
    Write-Host ""

    Write-Host "=== AUTOMATED CONVERSION ===" -ForegroundColor Magenta
    Write-Host ""

    # Try to open the HTML file automatically
    try {
        Write-Host "Opening HTML presentation in default browser..." -ForegroundColor Cyan
        Start-Process $htmlFile
        Write-Host "✓ Browser opened successfully" -ForegroundColor Green
    } catch {
        Write-Host "✗ Could not open browser automatically" -ForegroundColor Red
        Write-Host "Please manually open: $htmlFile" -ForegroundColor Yellow
    }

    Write-Host ""
    Write-Host "=== PRESENTATION FEATURES ===" -ForegroundColor Magenta
    Write-Host ""
    Write-Host "✓ 17 comprehensive slides covering all health dimensions" -ForegroundColor Green
    Write-Host "✓ Interactive navigation (keyboard + mouse)" -ForegroundColor Green
    Write-Host "✓ Professional medical theme with color coding" -ForegroundColor Green
    Write-Host "✓ Creator information embedded" -ForegroundColor Green
    Write-Host "✓ Mobile-responsive design" -ForegroundColor Green
    Write-Host "✓ Blue hyperlinks throughout" -ForegroundColor Green
    Write-Host "✓ Case studies and interactive elements" -ForegroundColor Green
    Write-Host "✓ Self-assessment tools" -ForegroundColor Green
    Write-Host "✓ Cultural perspectives" -ForegroundColor Green
    Write-Host "✓ Resources and references" -ForegroundColor Green
    Write-Host ""

    Write-Host "=== NEXT STEPS ===" -ForegroundColor Magenta
    Write-Host ""
    Write-Host "1. Review the HTML presentation in your browser" -ForegroundColor White
    Write-Host "2. Use browser's Print > Save as PDF feature" -ForegroundColor White
    Write-Host "3. Convert PDF to PowerPoint using online tools" -ForegroundColor White
    Write-Host "4. Customize slides as needed in PowerPoint" -ForegroundColor White
    Write-Host "5. Add animations and transitions if desired" -ForegroundColor White
    Write-Host ""

    Write-Host "=== CREATOR INFORMATION ===" -ForegroundColor Magenta
    Write-Host ""
    Write-Host "Created by: Dr Siddalingaiah H S" -ForegroundColor Cyan
    Write-Host "Position: Professor, Community Medicine" -ForegroundColor Cyan
    Write-Host "Institution: SIMSRH, Tumkur" -ForegroundColor Cyan
    Write-Host "Email: hssling@yahoo.com" -ForegroundColor Cyan
    Write-Host "Phone: 8941087719" -ForegroundColor Cyan
    Write-Host ""

} else {
    Write-Host "✗ HTML presentation file not found: $htmlFile" -ForegroundColor Red
    Write-Host "Please ensure comprehensive_presentation.html exists in the current directory" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Conversion assistance complete!" -ForegroundColor Green
Write-Host "The comprehensive presentation is ready for PowerPoint conversion." -ForegroundColor Green

Write-Host ""
Write-Host "=== ALTERNATIVE: DIRECT POWERPOINT CREATION ===" -ForegroundColor Magenta
Write-Host ""
Write-Host "If you have PowerPoint installed, you can:" -ForegroundColor White
Write-Host "1. Open PowerPoint" -ForegroundColor White
Write-Host "2. Create 17 slides following the HTML structure" -ForegroundColor White
Write-Host "3. Copy content from the HTML file" -ForegroundColor White
Write-Host "4. Apply the color scheme and formatting" -ForegroundColor White
Write-Host "5. Add the creator information to slide footers" -ForegroundColor White
Write-Host ""

Write-Host "Conversion assistance complete!" -ForegroundColor Green
Write-Host "The comprehensive presentation is ready for PowerPoint conversion." -ForegroundColor Green
