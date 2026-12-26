##### ​J1.2.254 GCSPUSHX

##### J1.2.254 GCSPUSHX

<div>

    // GCSPUSHX()
    // ==========
    // Called to push a GCS exception return record.
    func GCSPUSHX()
    begin
        let spsr : bits(64) = SPSR_ELx();
        AddGCSExRecord(ELR_ELx(), spsr, X{64}(30));
        PSTATE.EXLOCK = ‘0’;
        return;
    end;

</div>
