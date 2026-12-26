##### ​J1.4.88
CheckExternalDebugRequestEvents

##### J1.4.88 CheckExternalDebugRequestEvents

<div>

    // CheckExternalDebugRequestEvents()
    // =================================
    // Checks for all External Debug Request debug events.
    func CheckExternalDebugRequestEvents()
    begin
        CheckTRBEHalt();
        CheckPMUHalt();
        CheckEDBGRQ();
        return;
    end;

</div>
