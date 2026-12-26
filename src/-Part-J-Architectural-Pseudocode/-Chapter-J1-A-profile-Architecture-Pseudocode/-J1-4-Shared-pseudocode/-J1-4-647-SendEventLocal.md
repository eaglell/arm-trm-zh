##### ​J1.4.647 SendEventLocal

##### J1.4.647 SendEventLocal

<div>

    // SendEventLocal()
    // ================
    // Set the local Event Register of this PE.
    // When a PE executes the SEVL instruction, it causes this function to be executed.
    func SendEventLocal()
    begin
        EventRegister = ‘1’;
        return;
    end;

</div>
