##### ​J1.2.250 GCSPOPCX

##### J1.2.250 GCSPOPCX

<div>

    // GCSPOPCX()
    // ==========
    // Called to pop and compare a GCS exception return record.
    func GCSPOPCX()
    begin
        let spsr : bits(64) = SPSR_ELx();
        CheckGCSExRecord(ELR_ELx(), spsr, X{64}(30), GCSInstType_POPCX);
        PSTATE.EXLOCK = if GetCurrentEXLOCKEN() then ‘1’ else ‘0’;
        return;
    end;

</div>
