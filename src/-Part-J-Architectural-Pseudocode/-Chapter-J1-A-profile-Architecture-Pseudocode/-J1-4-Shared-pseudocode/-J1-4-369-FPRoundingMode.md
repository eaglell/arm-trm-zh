##### ​J1.4.369 FPRoundingMode

##### J1.4.369 FPRoundingMode

<div>

    // FPRoundingMode()
    // ================
    // Return the current floating-point rounding mode.
    func FPRoundingMode(fpcr : FPCR_Type) => FPRounding
    begin
        return FPDecodeRounding(fpcr.RMode);
    end;

</div>
