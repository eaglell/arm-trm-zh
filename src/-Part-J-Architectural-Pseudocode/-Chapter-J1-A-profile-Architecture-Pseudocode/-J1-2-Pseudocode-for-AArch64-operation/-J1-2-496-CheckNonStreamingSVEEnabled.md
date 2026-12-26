##### ​J1.2.496
CheckNonStreamingSVEEnabled

##### J1.2.496 CheckNonStreamingSVEEnabled

<div>

    // CheckNonStreamingSVEEnabled()
    // =============================
    // Checks for traps on SVE instructions that are not legal when executed in Streaming mode.
    func CheckNonStreamingSVEEnabled()
    begin
        CheckSVEEnabled();
        if IsFeatureImplemented(FEAT_SME) && PSTATE.SM == ‘1’ && !IsFullA64Enabled() then
            SMEAccessTrap(SMEExceptionType_Streaming, PSTATE.EL);
        end;
    end;

</div>
