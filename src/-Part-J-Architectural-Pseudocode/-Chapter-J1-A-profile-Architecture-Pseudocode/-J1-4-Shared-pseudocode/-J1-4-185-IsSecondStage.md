##### ​J1.4.185 IsSecondStage

##### J1.4.185 IsSecondStage

<div>

    // IsSecondStage()
    // ===============
    pure func IsSecondStage(fault : FaultRecord) => boolean
    begin
        assert fault.statuscode != Fault_None;
        return fault.secondstage;
    end;

</div>
