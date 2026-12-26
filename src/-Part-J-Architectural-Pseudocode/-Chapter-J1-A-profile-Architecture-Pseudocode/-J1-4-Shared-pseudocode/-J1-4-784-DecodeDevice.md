##### ​J1.4.784 DecodeDevice

##### J1.4.784 DecodeDevice

<div>

    // DecodeDevice()
    // ==============
    // Decode output Device type
    readonly func DecodeDevice(device : bits(2)) => DeviceType
    begin
        case device of
            when ‘00’ => return DeviceType_nGnRnE;
            when ‘01’ => return DeviceType_nGnRE;
            when ‘10’ => return DeviceType_nGRE;
            when ‘11’ => return DeviceType_GRE;
        end;
    end;

</div>
