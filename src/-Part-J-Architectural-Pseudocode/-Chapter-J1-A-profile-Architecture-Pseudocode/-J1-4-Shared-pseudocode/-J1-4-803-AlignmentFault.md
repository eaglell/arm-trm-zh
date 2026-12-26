##### ​J1.4.803 AlignmentFault

##### J1.4.803 AlignmentFault

<div>

    // AlignmentFault()
    // ================
    // Return a fault record indicating an Alignment fault not due to memory type has occurred
    // for a specific access
    func AlignmentFault(accdesc : AccessDescriptor, vaddress : bits(64)) => FaultRecord
    begin
        var fault : FaultRecord = NoFault(accdesc, vaddress);
        fault.statuscode        = Fault_Alignment;
        return fault;
    end;

</div>
