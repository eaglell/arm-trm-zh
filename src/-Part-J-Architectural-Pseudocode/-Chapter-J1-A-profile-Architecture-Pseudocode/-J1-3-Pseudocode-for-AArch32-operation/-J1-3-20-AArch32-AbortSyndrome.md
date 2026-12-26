##### ​J1.3.20 AArch32_AbortSyndrome

##### J1.3.20 AArch32_AbortSyndrome

<div>

    // AArch32_AbortSyndrome()
    // =======================
    // Creates an exception syndrome record for Abort exceptions
    // taken to Hyp mode
    // from an AArch32 translation regime.
    func AArch32_AbortSyndrome(exceptype : Exception, fault : FaultRecord,
                               target_el : bits(2)) => ExceptionRecord
    begin
        var except : ExceptionRecord = ExceptionSyndrome(exceptype);
        except.syndrome.iss = AArch32_FaultSyndrome(exceptype, fault);
        if exceptype == Exception_Watchpoint then
            except.vaddress = fault.watchptinfo.vaddress;
        else
            except.vaddress = ZeroExtend{64}(fault.vaddress);
        end;
        if IPAValid(fault) then
            except.ipavalid  = TRUE;
            except.NS        = if fault.ipaddress.paspace == PAS_NonSecure then ‘1’ else ‘0’;
            except.ipaddress = ZeroExtend{NUM_PABITS}(fault.ipaddress.address);
        else
            except.ipavalid = FALSE;
        end;
        return except;
    end;

</div>
