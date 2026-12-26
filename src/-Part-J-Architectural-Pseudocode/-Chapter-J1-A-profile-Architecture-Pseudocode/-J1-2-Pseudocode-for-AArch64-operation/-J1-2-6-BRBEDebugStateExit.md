##### ​J1.2.6 BRBEDebugStateExit

##### J1.2.6 BRBEDebugStateExit

<div>

    // BRBEDebugStateExit()
    // ====================
    // Called to write Debug state exit branch record when BRBE is active.
    func BRBEDebugStateExit(target_address : bits(64))
    begin
        if BranchRecordAllowed(PSTATE.EL) then
            // Debug state is a prohibited region, therefore ccu=1, cc=0, source_address=0
            let branch_type : bits(6) = ‘111001’;
            let ccu : bit             = ‘1’;
            let cc : bits(14)         = Zeros{14};
            let el : bits(2)          = PSTATE.EL;
            let mispredict : bit      = ‘0’;
            UpdateBranchRecordBuffer(ccu, cc, branch_type, el, mispredict,
                                     ‘01’, Zeros{64}, target_address);
            PMUEvent(PMU_EVENT_BRB_FILTRATE);
        end;
        return;
    end;

</div>
