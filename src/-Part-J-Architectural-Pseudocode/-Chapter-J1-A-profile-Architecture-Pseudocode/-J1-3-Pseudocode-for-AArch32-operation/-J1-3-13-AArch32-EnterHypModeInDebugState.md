##### ​J1.3.13
AArch32_EnterHypModeInDebugState

##### J1.3.13 AArch32_EnterHypModeInDebugState

<div>

    // AArch32_EnterHypModeInDebugState()
    // ==================================
    // Take an exception in Debug state to Hyp mode.
    noreturn func AArch32_EnterHypModeInDebugState(except : ExceptionRecord)
    begin
        SynchronizeContext();
        assert HaveEL(EL2) && CurrentSecurityState() == SS_NonSecure && ELUsingAArch32(EL2);
        AArch32_ReportHypEntry(except);
        AArch32_WriteMode(M32_Hyp);
        SPSR_curr() = ARBITRARY : bits(32);
        ELR_hyp()   = ARBITRARY : bits(32);
        // In Debug state, the PE always execute T32 instructions when in AArch32 state, and
        // PSTATE.[SS, A, I, F] are not observable so behave as UNKNOWN.
        PSTATE.T = ‘1’;                             // PSTATE.J is RES0
        PSTATE.[SS, A, I, F] = ARBITRARY : bits(4);
        DLR()   = ARBITRARY : bits(32);
        DSPSR() = ARBITRARY : bits(32);
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            DSPSR2() = ARBITRARY : bits(32);
        end;
        PSTATE.E  = HSCTLR().EE;
        PSTATE.IL = ‘0’;
        PSTATE.IT = ‘00000000’;
        if IsFeatureImplemented(FEAT_SSBS) then PSTATE.SSBS = ARBITRARY : bit; end;
        EDSCR().ERR = ‘1’;
        UpdateEDSCRFields();
        EndOfInstruction(EndOfInstructionReason_Exception);
    end;

</div>
