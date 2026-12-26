##### ​J1.4.179 IsDebugException

##### J1.4.179 IsDebugException

<div>

    // IsDebugException()
    // ==================
    pure func IsDebugException(fault : FaultRecord) => boolean
    begin
        assert fault.statuscode != Fault_None;
        return fault.statuscode == Fault_Debug;
    end;

</div>
