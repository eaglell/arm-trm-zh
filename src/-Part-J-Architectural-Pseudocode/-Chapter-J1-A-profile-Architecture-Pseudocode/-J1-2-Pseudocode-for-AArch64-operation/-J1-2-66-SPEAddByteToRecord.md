##### ​J1.2.66 SPEAddByteToRecord

##### J1.2.66 SPEAddByteToRecord

<div>

    // SPEAddByteToRecord()
    // ====================
    // Add one byte to a record and increase size property appropriately.
    func SPEAddByteToRecord(b : bits(8))
    begin
        assert SPERecordSize < SPEMaxRecordSize;
        SPERecordData[[SPERecordSize]] = b;
        SPERecordSize = SPERecordSize + 1;
    end;

</div>
