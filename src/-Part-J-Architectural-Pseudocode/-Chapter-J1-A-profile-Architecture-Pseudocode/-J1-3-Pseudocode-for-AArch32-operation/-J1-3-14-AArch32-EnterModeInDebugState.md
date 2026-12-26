##### ​J1.3.14
AArch32_EnterModeInDebugState

##### J1.3.14 AArch32_EnterModeInDebugState

<div>

    // AArch32_EnterModeInDebugState()
    // ===============================
    // Take an exception in Debug state to a mode other than Monitor and Hyp mode.
    noreturn func AArch32_EnterModeInDebugState(target_mode : bits(5))
    begin
        SynchronizeContext();
        assert ELUsingAArch32(EL1) && PSTATE.EL != EL2;
        if PSTATE.M == M32_Monitor then SCR().NS = ‘0’; end;
        AArch32_WriteMode(target_mode);
        SPSR_curr() = ARBITRARY : bits(32);
        R(14)       = ARBITRARY : bits(32);
        // In Debug state, the PE always execute T32 instructions when in AArch32 state, and
        // PSTATE.[SS, A, I, F] are not observable so behave as UNKNOWN.
        PSTATE.T = ‘1’;                             // PSTATE.J is RES0
        PSTATE.[SS, A, I, F] = ARBITRARY : bits(4);
        DLR() = ARBITRARY : bits(32);
        DSPSR() = ARBITRARY : bits(32);
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            DSPSR2() = ARBITRARY : bits(32);
        end;
        PSTATE.E  = SCTLR().EE;
        PSTATE.IL = ‘0’;
        PSTATE.IT = ‘00000000’;
        if IsFeatureImplemented(FEAT_PAN) && SCTLR().SPAN == ‘0’ then PSTATE.PAN = ‘1’; end;
        if IsFeatureImplemented(FEAT_SSBS) then PSTATE.SSBS = ARBITRARY : bit; end;
        EDSCR().ERR = ‘1’;
        UpdateEDSCRFields();                        // Update EDSCR PE state flags.
        EndOfInstruction(EndOfInstructionReason_Exception);
    end;

</div>
