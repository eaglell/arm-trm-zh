##### ​J1.2.168
AArch64_CheckFPAdvSIMDEnabled

##### J1.2.168 AArch64_CheckFPAdvSIMDEnabled

<div>

    // AArch64_CheckFPAdvSIMDEnabled()
    // ===============================
    func AArch64_CheckFPAdvSIMDEnabled()
    begin
        AArch64_CheckFPEnabled();
        // Check for illegal use of Advanced
        // SIMD in Streaming SVE Mode
        if IsFeatureImplemented(FEAT_SME) && PSTATE.SM == ‘1’ && !IsFullA64Enabled() then
            SMEAccessTrap(SMEExceptionType_Streaming, PSTATE.EL);
        end;
    end;

</div>
