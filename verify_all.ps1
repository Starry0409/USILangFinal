$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$original = @('validate_bnf.py','test_lexer.py','test_parser.py','test_symtable.py','test_scope_resolver.py','test_frames.py','test_parameters.py','test_dispatcher.py','test_gc.py','test_channels.py')
$missing = @()
foreach ($test in $original) {
    if (!(Test-Path $test)) { $missing += $test; Write-Warning "Missing original: $test"; continue }
    if ($test -eq 'validate_bnf.py') { python $test usilang.bnf } else { python $test }
    if ($LASTEXITCODE -ne 0) { throw "Failed: $test" }
}
foreach ($test in @('test_core_smoke.py','test_extended_parser.py','test_negative_cases.py','benchmark.py','benchmark_heap.py','benchmark_channels.py')) {
    python $test
    if ($LASTEXITCODE -ne 0) { throw "Failed: $test" }
}
if ($missing.Count -gt 0) { throw 'Original verification files still missing; full verification incomplete.' }
