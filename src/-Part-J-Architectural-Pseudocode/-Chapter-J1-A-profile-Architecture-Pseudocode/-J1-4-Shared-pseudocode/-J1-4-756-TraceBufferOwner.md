##### ​J1.4.756 TraceBufferOwner

##### J1.4.756 TraceBufferOwner

<div>

    // TraceBufferOwner()
    // ==================
    // Return the owning Security state and Exception level. Must only be called
    // when SelfHostedTraceEnabled() is TRUE.
    readonly func TraceBufferOwner() => (SecurityState, bits(2))
    begin
        assert IsFeatureImplemented(FEAT_TRBE);
        var owning_ss : SecurityState;
        var state_bits :  bits(3);
        if HaveEL(EL3) then
            (state_bits, -) = EffectiveMDCR_EL3_NSTB();
        else
            state_bits = if SecureOnlyImplementation() then ‘001’ else ‘011’;
        end;
        case state_bits of
            when ‘00x’ => owning_ss = SS_Secure;
            when ‘01x’ => owning_ss = SS_NonSecure;
            when ‘11x’ => owning_ss = SS_Realm;
        end;
        var owning_el : bits(2);
        if HaveEL(EL2) && (owning_ss != SS_Secure || IsSecureEL2Enabled()) then
            owning_el = if MDCR_EL2().E2TB == ‘00’ then EL2 else EL1;
        else
            owning_el = EL1;
        end;
        return (owning_ss, owning_el);
    end;

</div>
