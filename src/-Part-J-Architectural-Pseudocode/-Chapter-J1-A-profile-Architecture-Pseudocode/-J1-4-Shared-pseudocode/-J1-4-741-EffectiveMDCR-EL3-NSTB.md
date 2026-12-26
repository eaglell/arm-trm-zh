##### ​J1.4.741 EffectiveMDCR_EL3_NSTB

##### J1.4.741 EffectiveMDCR_EL3_NSTB

<div>

    // EffectiveMDCR_EL3_NSTB()
    // ========================
    // Return the Effective value of MDCR_EL3().[NSTBE, NSTB] field and whether it is a reserved value.
    readonly func EffectiveMDCR_EL3_NSTB() => (bits(3), boolean)
    begin
        var state_bits : bits(3);
        var reserved   : boolean = FALSE;
        if IsFeatureImplemented(FEAT_RME) then
            state_bits = MDCR_EL3().[NSTBE, NSTB];
            if state_bits == ‘10x’ || (!IsFeatureImplemented(FEAT_Secure) && state_bits == ‘00x’) then
                // Reserved value
                reserved = TRUE;
                (-, state_bits) = ConstrainUnpredictableBits{3}(Unpredictable_RESERVEDNSxB);
            end;
        else
            state_bits = ‘0’ :: MDCR_EL3().NSTB;
        end;
        return (state_bits, reserved);
    end;

</div>
