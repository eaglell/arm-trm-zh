##### ​J1.2.477 GetESR_ELx_ExType

##### J1.2.477 GetESR_ELx_ExType

<div>

    // GetESR_ELx_ExType()
    // ===================
    // Query the ESR_ELx to get the ExType field.
    func GetESR_ELx_ExType(el : bits(2)) =>  bits(4)
    begin
        let ec : bits(6) = ESR_EL(el).EC;
        assert ec == ‘101101’;
        return ESR_EL(el)[23:20];
    end;

</div>
