##### ​J1.3.93 CheckVFPEnabled

##### J1.3.93 CheckVFPEnabled

<div>

    // CheckVFPEnabled()
    // =================
    func CheckVFPEnabled(include_fpexc_check : boolean)
    begin
        let advsimd : boolean = FALSE;
        AArch32_CheckAdvSIMDOrFPEnabled(include_fpexc_check, advsimd);
        // Return from AArch32_CheckAdvSIMDOrFPEnabled() occurs only if VFP access is permitted
        return;
    end;

</div>
