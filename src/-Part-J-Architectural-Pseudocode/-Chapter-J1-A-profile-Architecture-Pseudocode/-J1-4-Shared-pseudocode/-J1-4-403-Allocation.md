##### ​J1.4.403 Allocation

##### J1.4.403 Allocation

<div>

    // Allocation hints
    // ================
    constant MemHint_No : bits(2)  = ‘00’;    // No Read-Allocate, No Write-Allocate
    constant MemHint_WA : bits(2)  = ‘01’;    // No Read-Allocate, Write-Allocate
    constant MemHint_RA : bits(2)  = ‘10’;    // Read-Allocate, No Write-Allocate
    constant MemHint_RWA : bits(2) = ‘11’;    // Read-Allocate, Write-Allocate

</div>
