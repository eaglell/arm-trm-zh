##### ​J1.4.252 HandleExternalReadAbort

##### J1.4.252 HandleExternalReadAbort

<div>

    // HandleExternalReadAbort()
    // =========================
    // Wrapper function for HandleExternalAbort function in case of an External
    // Abort on memory read.
    func HandleExternalReadAbort(memstatus : PhysMemRetStatus, memaddrdesc : AddressDescriptor,
                                 size : integer, accdesc : AccessDescriptor)
    begin
        let iswrite : boolean = FALSE;
        HandleExternalAbort(memstatus, iswrite, memaddrdesc, size, accdesc);
    end;

</div>
