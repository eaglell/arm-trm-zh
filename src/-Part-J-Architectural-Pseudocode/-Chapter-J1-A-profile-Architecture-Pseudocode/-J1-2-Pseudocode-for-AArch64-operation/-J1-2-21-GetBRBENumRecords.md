##### ​J1.2.21 GetBRBENumRecords

##### J1.2.21 GetBRBENumRecords

<div>

    // GetBRBENumRecords()
    // ===================
    // Returns the number of branch records implemented.
    func GetBRBENumRecords() => integer
    begin
        assert UInt(BRBIDR0_EL1().NUMREC) IN {0x08, 0x10, 0x20, 0x40};
        return ImpDefInt(“Number of BRBE Branch records”);
    end;

</div>
