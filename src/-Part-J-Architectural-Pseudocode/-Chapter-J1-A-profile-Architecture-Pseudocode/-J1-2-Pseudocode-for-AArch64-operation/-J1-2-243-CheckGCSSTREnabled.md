##### ​J1.2.243 CheckGCSSTREnabled

##### J1.2.243 CheckGCSSTREnabled

<div>

    // CheckGCSSTREnabled()
    // ====================
    // Trap GCSSTR or GCSSTTR instruction if trapping is enabled.
    func CheckGCSSTREnabled()
    begin
        case PSTATE.EL of
            when EL0 =>
                if GCSCRE0_EL1().STREn == ‘0’ then
                    if EL2Enabled() && HCR_EL2().TGE == ‘1’ then
                        GCSSTRTrapException(EL2);
                    else
                        GCSSTRTrapException(EL1);
                    end;
                end;
            when EL1 =>
                if GCSCR_EL1().STREn == ‘0’ then
                    GCSSTRTrapException(EL1);
                elsif (EL2Enabled() && (!HaveEL(EL3) || SCR_EL3().FGTEn == ‘1’) &&
                        HFGITR_EL2().nGCSSTR_EL1 == ‘0’) then
                    GCSSTRTrapException(EL2);
                end;
            when EL2 =>
                if GCSCR_EL2().STREn == ‘0’ then
                    GCSSTRTrapException(EL2);
                end;
            when EL3 =>
                if GCSCR_EL3().STREn == ‘0’ then
                    GCSSTRTrapException(EL3);
                end;
        end;
        return;
    end;

</div>
