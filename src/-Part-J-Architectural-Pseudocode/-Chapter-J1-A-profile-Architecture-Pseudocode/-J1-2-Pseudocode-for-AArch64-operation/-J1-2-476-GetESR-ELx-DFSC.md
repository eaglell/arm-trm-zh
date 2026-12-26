##### ​J1.2.476 GetESR_ELx_DFSC

##### J1.2.476 GetESR_ELx_DFSC

<div>

    // GetESR_ELx_DFSC()
    // =================
    // Query the ESR_ELx to get the DFSC field.
    func GetESR_ELx_DFSC(el : bits(2)) =>  bits(6)
    begin
        let ec : bits(6) = ESR_EL(el).EC;
        assert ec IN {‘10010x’, ‘101111’, ‘11010x’};
        return ESR_EL(el)[5:0];
    end;

</div>
