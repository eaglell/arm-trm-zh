##### ​J1.4.184 IsSErrorException

##### J1.4.184 IsSErrorException

<div>

    // IsSErrorException()
    // ===================
    // Returns TRUE if the abort currently being processed is an SError exception, and FALSE otherwise.
    func IsSErrorException(statuscode : Fault) => boolean
    begin
        assert statuscode != Fault_None;
        return (statuscode IN {Fault_AsyncExternal, Fault_AsyncParity});
    end;
    // IsSErrorException()
    // ===================
    func IsSErrorException(fault : FaultRecord) => boolean
    begin
        return IsSErrorException(fault.statuscode);
    end;
    // Add a specific type of return value for FaultSyndrome
    type IssType of record {
        iss : bits(25),
        iss2 : bits(24)
    };

</div>
