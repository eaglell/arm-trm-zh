##### ​J1.2.421 PSTATEField

##### J1.2.421 PSTATEField

<div>

    // PSTATEField
    // ===========
    // MSR (immediate) instruction destinations.
    type PSTATEField of enumeration {
                             PSTATEField_DAIFSet, PSTATEField_DAIFClr,
                             PSTATEField_PAN, // Armv8.1
                             PSTATEField_UAO, // Armv8.2
                             PSTATEField_DIT, // Armv8.4
                             PSTATEField_SSBS,
                             PSTATEField_TCO, // Armv8.5
                             PSTATEField_SVCRSM,
                             PSTATEField_SVCRZA,
                             PSTATEField_SVCRSMZA,
                             PSTATEField_ALLINT,
                             PSTATEField_PM,
                             PSTATEField_SP
                             };

</div>
