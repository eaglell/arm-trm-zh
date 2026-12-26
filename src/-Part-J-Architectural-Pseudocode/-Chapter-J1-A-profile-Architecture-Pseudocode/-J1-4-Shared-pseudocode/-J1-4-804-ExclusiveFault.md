##### ​J1.4.804 ExclusiveFault

##### J1.4.804 ExclusiveFault

<div>

    // ExclusiveFault()
    // ================
    // Return a fault record indicating a fault for an unsupported Exclusive access
    func ExclusiveFault(accdesc : AccessDescriptor, vaddress : bits(64)) => FaultRecord
    begin
        var fault : FaultRecord = NoFault(accdesc, vaddress);
        fault.statuscode        = Fault_Exclusive;
        return fault;
    end;

</div>
