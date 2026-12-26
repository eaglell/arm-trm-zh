##### ​J1.4.815 GPCFault

##### J1.4.815 GPCFault

<div>

    // GPCFault()
    // ==========
    // Constructs and returns a GPCF
    func GPCFault(gpf : GPCF, level : integer) => GPCFRecord
    begin
        var fault : GPCFRecord;
        fault.gpf   = gpf;
        fault.level = level;
        return fault;
    end;

</div>
