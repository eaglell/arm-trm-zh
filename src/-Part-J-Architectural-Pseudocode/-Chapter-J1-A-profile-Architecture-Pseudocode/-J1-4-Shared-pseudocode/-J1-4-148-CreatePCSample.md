##### ​J1.4.148 CreatePCSample

##### J1.4.148 CreatePCSample

<div>

    // CreatePCSample()
    // ================
    func CreatePCSample()
    begin
        // In a simple sequential execution of the program, CreatePCSample is executed each time the PE
        // executes an instruction that can be sampled. An implementation is not constrained such that
        // reads of EDPCSRlo return the current values of PC, etc.
        if PCSRSuspended() then return; end;
        pc_sample.valid = ExternalNoninvasiveDebugAllowed() && !Halted();
        pc_sample.pc = ThisInstrAddr{64}();
        pc_sample.el = PSTATE.EL;
        pc_sample.rw = if UsingAArch32() then ‘0’ else ‘1’;
        pc_sample.ss = CurrentSecurityState();
        pc_sample.contextidr = if ELUsingAArch32(EL1) then CONTEXTIDR() else CONTEXTIDR_EL1()[31:0];
        pc_sample.has_el2 = PSTATE.EL != EL3 && EL2Enabled();
        if pc_sample.has_el2 then
            pc_sample.vmid = VMID();
            if ((IsFeatureImplemented(FEAT_VHE) || IsFeatureImplemented(FEAT_Debugv8p2)) &&
                  !ELUsingAArch32(EL2)) then
                pc_sample.contextidr_el2 = CONTEXTIDR_EL2()[31:0];
            else
                pc_sample.contextidr_el2 = ARBITRARY : bits(32);
            end;
            pc_sample.el0h = PSTATE.EL == EL0 && IsInHost();
        end;
        return;
    end;

</div>
