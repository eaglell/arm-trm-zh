##### ​J1.2.293 AArch64_S2OutputMECID

##### J1.2.293 AArch64_S2OutputMECID

<div>

    // AArch64_S2OutputMECID()
    // =======================
    // Returns the output MECID for stage 2 address translation.
    func AArch64_S2OutputMECID{N}(walkparams : S2TTWParams, paspace : PASpace,
                                  descriptor : bits(N)) => bits(16)
    begin
        assert N IN {64, 128};
        if walkparams.emec == ‘0’ then
            return DEFAULT_MECID;
        end;
        if paspace != PAS_Realm then
            return DEFAULT_MECID;
        end;
        if EffectiveSCR_EL3_MECEn() == ‘0’ then
            return DEFAULT_MECID;
        end;
        let descriptor_amec : bit = (if walkparams.d128 == ‘1’ then descriptor[108]
                                        else descriptor[63]);
        if descriptor_amec == ‘0’ then
            return VMECID_P_EL2().MECID;
        else
            return VMECID_A_EL2().MECID;
        end;
    end;

</div>
