#!/bin/bash

export PATH=/usr/local/bin:$PATH

DB_USER="a4mbbclogacc"  # a4mbbclogacc
DB_PASS="????"
DB_NAME="????"  # logaccng

psql -U your_username -d your_database -c "CALL f_partition_test_request_details_sync_p();"

echo "[$(date)] f_partition_test_request_details_sync_p process finished" >> /var/log/f_partition_test_request_details_sync_p.log


#进入到数据库服务器里面手动调用一次:
#echo "[$(date)] 开始执行存储过程" >> /var/log/f_partition_test_request_details_sync_p.log
#psql -U your_username -d your_database -c "CALL f_partition_test_request_details_sync_p();" >> /var/log/f_partition_test_request_details_sync_p.log 2>&1
#echo "[$(date)] 执行结束" >> /var/log/f_partition_test_request_details_sync_p.log

#定时调用
# 每天凌晨2点执行
#0 2 * * * /path/to/run_stored_proc.sh
# 每小时的30分钟执行
#30 * * * * /path/to/run_stored_proc.sh
# 每周一上午8点执行
#0 8 * * 1 /path/to/run_stored_proc.sh