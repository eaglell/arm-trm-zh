##### ​J1.2.85
SPEGetDataSourcePayloadSize

##### J1.2.85 SPEGetDataSourcePayloadSize

<div>

    // SPEGetDataSourcePayloadSize()
    // =============================
    // Returns the size of the Data Source payload in bytes.
    func SPEGetDataSourcePayloadSize() => integer{1..2}
    begin
        return ImpDefInt(“SPE Data Source packet payload size”) as integer{1..2};
    end;

</div>
