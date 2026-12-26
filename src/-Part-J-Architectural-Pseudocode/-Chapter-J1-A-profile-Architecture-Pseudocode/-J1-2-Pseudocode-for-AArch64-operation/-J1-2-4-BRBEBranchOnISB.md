##### ​J1.2.4 BRBEBranchOnISB

##### J1.2.4 BRBEBranchOnISB

<div>

    // BRBEBranchOnISB()
    // =================
    // Returns TRUE if ISBs generate Branch records, and FALSE otherwise.
    func BRBEBranchOnISB() => boolean
    begin
        return ImpDefBool(“ISB generates Branch records”);
    end;

</div>
