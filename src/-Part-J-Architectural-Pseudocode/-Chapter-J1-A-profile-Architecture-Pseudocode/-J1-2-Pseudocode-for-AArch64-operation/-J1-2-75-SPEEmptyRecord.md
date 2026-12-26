##### ​J1.2.75 SPEEmptyRecord

##### J1.2.75 SPEEmptyRecord

<div>

    // SPEEmptyRecord()
    // ================
    // Reset record data.
    func SPEEmptyRecord()
    begin
        SPERecordSize = 0;
        for i = 0 to (SPEMaxRecordSize - 1) do
            SPERecordData[[i]] = Zeros{8};
        end;
    end;

</div>
