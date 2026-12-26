##### ​J1.2.294 AArch64_S2TTWalkMECID

##### J1.2.294 AArch64_S2TTWalkMECID

<div>

    // AArch64_S2TTWalkMECID()
    // =======================
    // Returns the associated MECID for the stage 2 translation table walk of the
    // given Security state.
    func AArch64_S2TTWalkMECID(emec : bit, ss : SecurityState) => bits(16)
    begin
        if emec == ‘0’ then
            return DEFAULT_MECID;
        end;
        if ss != SS_Realm then
            return DEFAULT_MECID;
        end;
        if EffectiveSCR_EL3_MECEn() == ‘0’ then
            return DEFAULT_MECID;
        end;
        // Stage 2 translation might later override the MECID according to AMEC configuration
        return VMECID_P_EL2().MECID;
    end;

</div>
