##### ​J1.4.843
CreateFaultyAddressDescriptor

##### J1.4.843 CreateFaultyAddressDescriptor

<div>

    // CreateFaultyAddressDescriptor()
    // ===============================
    // Set internal members for address descriptor type with values indicating error
    func CreateFaultyAddressDescriptor(fault : FaultRecord) => AddressDescriptor
    begin
        var addrdesc : AddressDescriptor;
        addrdesc.vaddress = fault.vaddress;
        addrdesc.fault    = fault;
        return addrdesc;
    end;

</div>
