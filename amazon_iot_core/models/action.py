from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloudwatch_alarm_action import CloudwatchAlarmAction, CloudwatchAlarmActionDict
from .cloudwatch_logs_action import CloudwatchLogsAction, CloudwatchLogsActionDict
from .cloudwatch_metric_action import CloudwatchMetricAction, CloudwatchMetricActionDict
from .dynamo_d_bv2_action import DynamoDBv2Action, DynamoDBv2ActionDict
from .dynamo_db_action import DynamoDbAction, DynamoDbActionDict
from .elasticsearch_action import ElasticsearchAction, ElasticsearchActionDict
from .firehose_action import FirehoseAction, FirehoseActionDict
from .http_action import HttpAction, HttpActionDict
from .influx_db_action import InfluxDbAction, InfluxDbActionDict
from .iot_analytics_action import IotAnalyticsAction, IotAnalyticsActionDict
from .iot_events_action import IotEventsAction, IotEventsActionDict
from .iot_site_wise_action import IotSiteWiseAction, IotSiteWiseActionDict
from .kafka_action import KafkaAction, KafkaActionDict
from .kinesis_action import KinesisAction, KinesisActionDict
from .lambda_action import LambdaAction, LambdaActionDict
from .location_action import LocationAction, LocationActionDict
from .open_search_action import OpenSearchAction, OpenSearchActionDict
from .republish_action import RepublishAction, RepublishActionDict
from .s3_action import S3Action, S3ActionDict
from .salesforce_action import SalesforceAction, SalesforceActionDict
from .sns_action import SnsAction, SnsActionDict
from .sqs_action import SqsAction, SqsActionDict
from .step_functions_action import StepFunctionsAction, StepFunctionsActionDict
from .timestream_action import TimestreamAction, TimestreamActionDict


class Action(SdkBaseModel):
    dynamo_db: Optional[DynamoDbAction] = Field(default=UNSET, alias="dynamoDB")
    dynamo_d_bv2: Optional[DynamoDBv2Action] = Field(default=UNSET, alias="dynamoDBv2")
    lambda_: Optional[LambdaAction] = Field(default=UNSET, alias="lambda")
    sns: Optional[SnsAction] = UNSET
    sqs: Optional[SqsAction] = UNSET
    kinesis: Optional[KinesisAction] = UNSET
    republish: Optional[RepublishAction] = UNSET
    s3: Optional[S3Action] = UNSET
    firehose: Optional[FirehoseAction] = UNSET
    cloudwatch_metric: Optional[CloudwatchMetricAction] = Field(default=UNSET, alias="cloudwatchMetric")
    cloudwatch_alarm: Optional[CloudwatchAlarmAction] = Field(default=UNSET, alias="cloudwatchAlarm")
    cloudwatch_logs: Optional[CloudwatchLogsAction] = Field(default=UNSET, alias="cloudwatchLogs")
    elasticsearch: Optional[ElasticsearchAction] = UNSET
    salesforce: Optional[SalesforceAction] = UNSET
    iot_analytics: Optional[IotAnalyticsAction] = Field(default=UNSET, alias="iotAnalytics")
    iot_events: Optional[IotEventsAction] = Field(default=UNSET, alias="iotEvents")
    iot_site_wise: Optional[IotSiteWiseAction] = Field(default=UNSET, alias="iotSiteWise")
    step_functions: Optional[StepFunctionsAction] = Field(default=UNSET, alias="stepFunctions")
    timestream: Optional[TimestreamAction] = UNSET
    http: Optional[HttpAction] = UNSET
    kafka: Optional[KafkaAction] = UNSET
    open_search: Optional[OpenSearchAction] = Field(default=UNSET, alias="openSearch")
    location: Optional[LocationAction] = UNSET
    influx_db: Optional[InfluxDbAction] = Field(default=UNSET, alias="influxDB")


class ActionDict(TypedDict):
    dynamo_db: NotRequired[DynamoDbActionDict]
    dynamo_d_bv2: NotRequired[DynamoDBv2ActionDict]
    lambda_: NotRequired[LambdaActionDict]
    sns: NotRequired[SnsActionDict]
    sqs: NotRequired[SqsActionDict]
    kinesis: NotRequired[KinesisActionDict]
    republish: NotRequired[RepublishActionDict]
    s3: NotRequired[S3ActionDict]
    firehose: NotRequired[FirehoseActionDict]
    cloudwatch_metric: NotRequired[CloudwatchMetricActionDict]
    cloudwatch_alarm: NotRequired[CloudwatchAlarmActionDict]
    cloudwatch_logs: NotRequired[CloudwatchLogsActionDict]
    elasticsearch: NotRequired[ElasticsearchActionDict]
    salesforce: NotRequired[SalesforceActionDict]
    iot_analytics: NotRequired[IotAnalyticsActionDict]
    iot_events: NotRequired[IotEventsActionDict]
    iot_site_wise: NotRequired[IotSiteWiseActionDict]
    step_functions: NotRequired[StepFunctionsActionDict]
    timestream: NotRequired[TimestreamActionDict]
    http: NotRequired[HttpActionDict]
    kafka: NotRequired[KafkaActionDict]
    open_search: NotRequired[OpenSearchActionDict]
    location: NotRequired[LocationActionDict]
    influx_db: NotRequired[InfluxDbActionDict]
