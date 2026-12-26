##### ​J1.2.746 AArch64_nTFaults

##### J1.2.746 AArch64_nTFaults

<div>

    // AArch64_nTFaults()
    // ==================
    // Identify whether the nT bit in a block or table descriptor is effectively set
    // causing a translation fault
    func AArch64_nTFaults{N}(d128 : bit, descriptor : bits(N)) => boolean
    begin
        if !IsFeatureImplemented(FEAT_BBML1) then
            return FALSE;
        end;
        let nT : bit = if d128 == ‘1’ then descriptor[6] else descriptor[16];
        return nT == ‘1’ && ImpDefBool(“nT bit causes Translation Fault”);
    end;

</div>
