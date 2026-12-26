##### ​J1.2.253 GCSPUSHM

##### J1.2.253 GCSPUSHM

<div>

    // GCSPUSHM()
    // ==========
    // Called to push a GCS procedure return record.
    func GCSPUSHM(value : bits(64))
    begin
        AddGCSRecord(value);
        return;
    end;

</div>
