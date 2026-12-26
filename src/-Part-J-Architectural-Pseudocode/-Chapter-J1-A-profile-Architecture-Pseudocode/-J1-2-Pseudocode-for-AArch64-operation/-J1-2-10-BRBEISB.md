##### ​J1.2.10 BRBEISB

##### J1.2.10 BRBEISB

<div>

    // BRBEISB()
    // =========
    // Handles ISB instruction for BRBE.
    func BRBEISB()
    begin
        let branch_conditional : boolean = FALSE;
        BRBEBranch(BranchType_DIR, branch_conditional, PC64() + 4);
    end;

</div>
