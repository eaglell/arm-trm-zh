##### ​J1.4.24 AllowExternalPMUAccess

##### J1.4.24 AllowExternalPMUAccess

<div>

    // AllowExternalPMUAccess()
    // ========================
    // Returns TRUE if an external debug interface access to the PMU registers is
    // allowed for the given Security state, FALSE otherwise.
    func AllowExternalPMUAccess(addrdesc : AddressDescriptor) => boolean
    begin
        // The access may also be subject to OS Lock, power-down, etc.
        if IsFeatureImplemented(FEAT_RME) then
            case MDCR_EL3().[EPMADE, EPMAD] of
                when ‘00’ => return TRUE;
                when ‘01’ => return addrdesc.paddress.paspace IN {PAS_Root, PAS_Secure};
                when ‘10’ => return addrdesc.paddress.paspace IN {PAS_Root, PAS_Realm};
                when ‘11’ => return addrdesc.paddress.paspace == PAS_Root;
            end;
        end;
        if IsFeatureImplemented(FEAT_Debugv8p4) then
            if addrdesc.paddress.paspace == PAS_Secure then return TRUE; end;
        else
            if !ExternalInvasiveDebugEnabled() then return FALSE; end;
            if ExternalSecureInvasiveDebugEnabled() then return TRUE; end;
        end;
        if HaveEL(EL3) then
            let EPMAD_bit : bit = if ELUsingAArch32(EL3) then SDCR().EPMAD else MDCR_EL3().EPMAD;
            return EPMAD_bit == ‘0’;
        else
            return NonSecureOnlyImplementation();
        end;
    end;

</div>
