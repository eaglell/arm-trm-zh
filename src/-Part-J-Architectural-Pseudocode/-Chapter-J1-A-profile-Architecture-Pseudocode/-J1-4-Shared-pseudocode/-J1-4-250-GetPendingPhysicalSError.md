##### ​J1.4.250 GetPendingPhysicalSError

##### J1.4.250 GetPendingPhysicalSError

<div>

    // GetPendingPhysicalSError()
    // ==========================
    // Returns the FaultRecord containing details of pending Physical SError exception.
    impdef func GetPendingPhysicalSError() => FaultRecord
    begin
        return ARBITRARY : FaultRecord;
    end;

</div>
