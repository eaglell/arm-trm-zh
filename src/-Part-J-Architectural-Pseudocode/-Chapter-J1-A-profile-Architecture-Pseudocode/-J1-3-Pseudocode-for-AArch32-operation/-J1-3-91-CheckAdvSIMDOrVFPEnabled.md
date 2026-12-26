##### ​J1.3.91 CheckAdvSIMDOrVFPEnabled

##### J1.3.91 CheckAdvSIMDOrVFPEnabled

<div>

    // CheckAdvSIMDOrVFPEnabled()
    // ==========================
    func CheckAdvSIMDOrVFPEnabled(include_fpexc_check : boolean, advsimd : boolean)
    begin
        AArch32_CheckAdvSIMDOrFPEnabled(include_fpexc_check, advsimd);
        // Return from AArch32_CheckAdvSIMDOrFPEnabled() occurs only if VFP access is permitted
        return;
    end;

</div>
