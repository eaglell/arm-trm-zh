##### ​J1.4.254 HandleExternalWriteAbort

##### J1.4.254 HandleExternalWriteAbort

<div>

    // HandleExternalWriteAbort()
    // ==========================
    // Wrapper function for HandleExternalAbort function in case of an External
    // Abort on memory write.
    func HandleExternalWriteAbort(memstatus : PhysMemRetStatus, memaddrdesc : AddressDescriptor,
                                  size : integer, accdesc : AccessDescriptor)
    begin
        let iswrite : boolean = TRUE;
        HandleExternalAbort(memstatus, iswrite, memaddrdesc, size, accdesc);
    end;

</div>
