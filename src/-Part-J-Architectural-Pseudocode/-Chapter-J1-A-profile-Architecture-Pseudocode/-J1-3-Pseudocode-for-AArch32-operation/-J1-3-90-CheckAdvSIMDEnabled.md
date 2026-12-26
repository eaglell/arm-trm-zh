##### ​J1.3.90 CheckAdvSIMDEnabled

##### J1.3.90 CheckAdvSIMDEnabled

<div>

    // CheckAdvSIMDEnabled()
    // =====================
    func CheckAdvSIMDEnabled()
    begin
        let fpexc_check : boolean = TRUE;
        let advsimd : boolean = TRUE;
        AArch32_CheckAdvSIMDOrFPEnabled(fpexc_check, advsimd);
        // Return from AArch32_CheckAdvSIMDOrFPEnabled() occurs
        // only if Advanced SIMD access is permitted
        // Make temporary copy of D registers
        // _Dclone[] is used as input data for instruction pseudocode
        for i = 0 to 31 do
            _Dclone[[i]] = D(i);
        end;
        return;
    end;

</div>
