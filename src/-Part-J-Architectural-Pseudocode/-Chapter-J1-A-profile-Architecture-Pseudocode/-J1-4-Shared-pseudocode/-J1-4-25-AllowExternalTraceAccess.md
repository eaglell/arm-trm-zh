##### ​J1.4.25 AllowExternalTraceAccess

##### J1.4.25 AllowExternalTraceAccess

<div>

    // AllowExternalTraceAccess()
    // ==========================
    // Returns TRUE if an external Trace access to the Trace registers is allowed for the
    // given PAS, FALSE otherwise.
    func AllowExternalTraceAccess(addrdesc : AddressDescriptor) => boolean
    begin
        // The access may also be subject to OS lock, power-down, etc.
        if !IsFeatureImplemented(FEAT_TRBE) then return TRUE; end;
        assert IsFeatureImplemented(FEAT_Debugv8p4);
        if IsFeatureImplemented(FEAT_RME) then
            case MDCR_EL3().[ETADE, ETAD] of
                when ‘00’ => return TRUE;
                when ‘01’ => return addrdesc.paddress.paspace IN {PAS_Root, PAS_Secure};
                when ‘10’ => return addrdesc.paddress.paspace IN {PAS_Root, PAS_Realm};
                when ‘11’ => return addrdesc.paddress.paspace == PAS_Root;
            end;
        end;
        if addrdesc.paddress.paspace == PAS_Secure then return TRUE; end;
        if HaveEL(EL3) then
            // External Trace access is not supported for EL3 using AArch32
            assert !ELUsingAArch32(EL3);
            return MDCR_EL3().ETAD == ‘0’;
        else
            return NonSecureOnlyImplementation();
        end;
    end;

</div>
