##### ​J1.2.89 SPEISB

##### J1.2.89 SPEISB

<div>

    // SPEISB()
    // ========
    // Called by ISB instruction, correctly calls SPEBranch to save previous branches.
    func SPEISB()
    begin
        let address : bits(64)           = PC64() + 4;
        let branch_type : BranchType     = BranchType_DIR;
        let branch_conditional : boolean = FALSE;
        let taken : boolean              = FALSE;
        let is_isb : boolean             = TRUE;
        SPEBranch{64}(address, branch_type, branch_conditional, taken, is_isb);
    end;

</div>
