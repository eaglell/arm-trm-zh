##### ​J1.4.607 ValidSecurityStateAtEL

##### J1.4.607 ValidSecurityStateAtEL

<div>

    // ValidSecurityStateAtEL()
    // ========================
    // Returns TRUE if the current settings and architecture choices for this
    // implementation permit a valid Security state at the indicated EL.
    func ValidSecurityStateAtEL(el : bits(2)) => boolean
    begin
        if !HaveEL(el) then
            return FALSE;
        end;
        if el == EL3 then
            return TRUE;
        end;
        if IsFeatureImplemented(FEAT_RME) then
            let effective_nse_ns : bits(2) = EffectiveSCR_EL3_NSE() :: EffectiveSCR_EL3_NS();
            if effective_nse_ns == ‘10’ then
                return FALSE;
            end;
        end;
        if el == EL2 then
            return EL2Enabled();
        end;
        return TRUE;
    end;

</div>
