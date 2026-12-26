##### ​J1.2.67 SPEAddPacketToRecord

##### J1.2.67 SPEAddPacketToRecord

<div>

    // SPEAddPacketToRecord()
    // ======================
    // Add passed header and payload data to the record.
    // Payload must be a multiple of 8.
    func SPEAddPacketToRecord{N}(header_hi : bits(2), header_lo : bits(4),
                                 payload : bits(N))
    begin
        assert N MOD 8 == 0;
        var sz : bits(2);
        case N of
            when 8    => sz = ‘00’;
            when 16   => sz = ‘01’;
            when 32   => sz = ‘10’;
            when 64   => sz = ‘11’;
            otherwise => unreachable;
        end;
        let header : bits(8) = header_hi::sz::header_lo;
        SPEAddByteToRecord(header);
        for i = 0 to (N DIV 8)-1 do
            SPEAddByteToRecord(payload[(i * 8) +: 8]);
        end;
    end;

</div>
