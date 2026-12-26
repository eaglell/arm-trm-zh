##### ​J1.4.520 Hint_Branch

##### J1.4.520 Hint_Branch

<div>

    // Hint_Branch()
    // =============
    // Report the hint passed to BranchTo() and BranchToAddr(), for consideration when processing
    // the next instruction.
    impdef func Hint_Branch(hint : BranchType)
    begin
        Branchtypetaken = hint;
        return;
    end;

</div>
