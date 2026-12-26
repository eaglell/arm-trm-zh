##### ​J1.2.55 EffectiveMDCR_EL3_NSPB

##### J1.2.55 EffectiveMDCR_EL3_NSPB

<div>

    // EffectiveMDCR_EL3_NSPB()
    // ========================
    // Return the Effective value of MDCR_EL3.[NSPBE, NSPB] field and whether it is a reserved value.
    readonly func EffectiveMDCR_EL3_NSPB() => (bits(3), boolean)
    begin
        var state_bits : bits(3);
        var reserved : boolean = FALSE;
        if IsFeatureImplemented(FEAT_RME) then
            state_bits = MDCR_EL3().[NSPBE, NSPB];
            if state_bits == ‘10x’ || (!IsFeatureImplemented(FEAT_Secure) && state_bits == ‘00x’) then
                // Reserved value
                reserved = TRUE;
                (-, state_bits) = ConstrainUnpredictableBits{3}(Unpredictable_RESERVEDNSxB);
            end;
        else
            state_bits = ‘0’ :: MDCR_EL3().NSPB;
        end;
        return (state_bits, reserved);
    end;

</div>
