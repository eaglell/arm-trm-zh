##### ​J1.4.709
ConstrainUnpredictableBool

##### J1.4.709 ConstrainUnpredictableBool

<div>

    // ConstrainUnpredictableBool()
    // ============================
    // This is a variant of the ConstrainUnpredictable function where the result is either
    // Constraint_TRUE or Constraint_FALSE.
    readonly impdef func ConstrainUnpredictableBool(which : Unpredictable) => boolean
    begin
        let c : Constraint = ConstrainUnpredictable(which);
        assert c IN {Constraint_TRUE, Constraint_FALSE};
        return (c == Constraint_TRUE);
    end;

</div>
