##### ​J1.4.86 CheckEDBGRQ

##### J1.4.86 CheckEDBGRQ

<div>

    // CheckEDBGRQ()
    // =============
    // Checks IMPLEMENTATION DEFINED EDBGRQ Input Signal of external debug interface.
    // This is an example of an IMPLEMENTATION DEFINED source of External Debug Request debug events.
    func CheckEDBGRQ()
    begin
        if EDBGRQ == HIGH then
            ExternalDebugRequest();
        end;
    end;

</div>
