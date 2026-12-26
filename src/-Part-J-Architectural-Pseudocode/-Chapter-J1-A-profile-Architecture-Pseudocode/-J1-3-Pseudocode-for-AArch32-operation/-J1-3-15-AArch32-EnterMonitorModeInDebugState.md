##### ​J1.3.15
AArch32_EnterMonitorModeInDebugState

##### J1.3.15 AArch32_EnterMonitorModeInDebugState

<div>

    // AArch32_EnterMonitorModeInDebugState()
    // ======================================
    // Take an exception in Debug state to Monitor mode.
    noreturn func AArch32_EnterMonitorModeInDebugState()
    begin
        SynchronizeContext();
        assert HaveEL(EL3) && ELUsingAArch32(EL3);
        let from_secure : boolean = CurrentSecurityState() == SS_Secure;
        if PSTATE.M == M32_Monitor then SCR().NS = ‘0’; end;
        AArch32_WriteMode(M32_Monitor);
        SPSR_curr() = ARBITRARY : bits(32);
        R(14) = ARBITRARY : bits(32);
        // In Debug state, the PE always execute T32 instructions when in AArch32 state, and
        // PSTATE.[SS, A, I, F] are not observable so behave as UNKNOWN.
        PSTATE.T = ‘1’;                             // PSTATE.J is RES0
        PSTATE.[SS, A, I, F] = ARBITRARY : bits(4);
        PSTATE.E = SCTLR().EE;
        PSTATE.IL = ‘0’;
        PSTATE.IT = ‘00000000’;
        if IsFeatureImplemented(FEAT_PAN) then
            if !from_secure then
                PSTATE.PAN = ‘0’;
            elsif SCTLR().SPAN == ‘0’ then
                PSTATE.PAN = ‘1’;
            end;
        end;
        if IsFeatureImplemented(FEAT_SSBS) then PSTATE.SSBS = ARBITRARY : bit; end;
        DLR() = ARBITRARY : bits(32);
        DSPSR() = ARBITRARY : bits(32);
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            DSPSR2() = ARBITRARY : bits(32);
        end;
        EDSCR().ERR = ‘1’;
        UpdateEDSCRFields();                        // Update EDSCR PE state flags.
        EndOfInstruction(EndOfInstructionReason_Exception);
    end;

</div>
