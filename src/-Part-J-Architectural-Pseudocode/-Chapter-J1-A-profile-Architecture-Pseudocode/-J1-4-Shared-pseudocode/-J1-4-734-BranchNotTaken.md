##### ​J1.4.734 BranchNotTaken

##### J1.4.734 BranchNotTaken

<div>

    // BranchNotTaken()
    // ================
    // Called when a branch is not taken.
    func BranchNotTaken(branchtype : BranchType, branch_conditional : boolean)
    begin
        let branchtaken : boolean = FALSE;
        if IsFeatureImplemented(FEAT_SPE) then
            SPEBranch{64}(ARBITRARY : bits(64), branchtype, branch_conditional, branchtaken);
        end;
        return;
    end;

</div>
