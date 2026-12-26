##### ​J1.2.534 IsOriginalSVEEnabled

##### J1.2.534 IsOriginalSVEEnabled

<div>

    // IsOriginalSVEEnabled()
    // ======================
    // Returns TRUE if access to SVE functionality is enabled at the target
    // exception level and FALSE otherwise.
    func IsOriginalSVEEnabled(el : bits(2)) => boolean
    begin
        var disabled : boolean;
        if ELUsingAArch32(el) then
            return FALSE;
        end;
        // Check if access disabled in CPACR_EL1
        if el IN {EL0, EL1} && !IsInHost() then
            // Check SVE at EL0/EL1
            case CPACR_EL1().ZEN of
                when ‘x0’ => disabled = TRUE;
                when ‘01’ => disabled = el == EL0;
                when ‘11’ => disabled = FALSE;
            end;
            if disabled then return FALSE; end;
        end;
        // Check if access disabled in CPTR_EL2
        if el IN {EL0, EL1, EL2} && EL2Enabled() then
            if ELIsInHost(EL2) then
                case CPTR_EL2().ZEN of
                    when ‘x0’ => disabled = TRUE;
                    when ‘01’ => disabled = el == EL0 && HCR_EL2().TGE == ‘1’;
                    when ‘11’ => disabled = FALSE;
                end;
                if disabled then return FALSE; end;
            else
                if CPTR_EL2().TZ == ‘1’ then return FALSE; end;
            end;
        end;
        // Check if access disabled in CPTR_EL3
        if HaveEL(EL3) then
            if CPTR_EL3().EZ == ‘0’ then return FALSE; end;
        end;
        return TRUE;
    end;

</div>
