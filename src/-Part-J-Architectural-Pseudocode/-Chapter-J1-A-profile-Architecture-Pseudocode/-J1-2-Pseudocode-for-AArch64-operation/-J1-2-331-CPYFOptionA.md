##### ​J1.2.331 CPYFOptionA

##### J1.2.331 CPYFOptionA

<div>

    // CPYFOptionA()
    // =============
    // Returns TRUE if the implementation uses Option A for the
    // CPYF* instructions, and FALSE otherwise.
    func CPYFOptionA() => boolean
    begin
        return ImpDefBool(“CPYF* instructions use Option A”);
    end;

</div>
