from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accept_certificate_transfer import AcceptCertificateTransfer
from .apis.active_violations import ActiveViolations
from .apis.attached_policies import AttachedPolicies
from .apis.audit import Audit
from .apis.authorizer import Authorizer
from .apis.authorizers import Authorizers
from .apis.behavior_model_training import BehaviorModelTraining
from .apis.billing_groups import BillingGroups
from .apis.cacertificate_api import CacertificateApi
from .apis.cacertificates import Cacertificates
from .apis.cancel_certificate_transfer import CancelCertificateTransfer
from .apis.certificate_api import CertificateApi
from .apis.certificate_providers import CertificateProviders
from .apis.certificates import Certificates
from .apis.certificates_by_ca import CertificatesByCa
from .apis.certificates_out_going import CertificatesOutGoing
from .apis.command_executions import CommandExecutions
from .apis.commands import Commands
from .apis.confirmdestination import Confirmdestination
from .apis.custom_metric import CustomMetric
from .apis.custom_metrics import CustomMetrics
from .apis.data import Data
from .apis.default_authorizer import DefaultAuthorizer
from .apis.destinations import Destinations
from .apis.detect import Detect
from .apis.device_profiles import DeviceProfiles
from .apis.dimensions import Dimensions
from .apis.domain_configurations import DomainConfigurations
from .apis.dynamic_thing_groups import DynamicThingGroups
from .apis.effective_policies import EffectivePolicies
from .apis.endpoint import Endpoint
from .apis.event_configurations import EventConfigurations
from .apis.fleet_metric import FleetMetric
from .apis.fleet_metrics import FleetMetrics
from .apis.fuota_tasks import FuotaTasks
from .apis.indexing import Indexing
from .apis.indices import Indices
from .apis.job_templates import JobTemplates
from .apis.jobs import Jobs
from .apis.keys_and_certificate import KeysAndCertificate
from .apis.log_levels import LogLevels
from .apis.logging_options_api import LoggingOptionsApi
from .apis.managed_job_templates import ManagedJobTemplates
from .apis.metric_values import MetricValues
from .apis.mitigationactions import Mitigationactions
from .apis.multicast_groups import MulticastGroups
from .apis.network_analyzer_configurations_api import NetworkAnalyzerConfigurationsApi
from .apis.operations import Operations
from .apis.ota_updates import OtaUpdates
from .apis.packages import Packages
from .apis.partner_accounts import PartnerAccounts
from .apis.policies import Policies
from .apis.policy_principals import PolicyPrincipals
from .apis.policy_targets import PolicyTargets
from .apis.position_configurations import PositionConfigurations
from .apis.principal_policies import PrincipalPolicies
from .apis.principals import Principals
from .apis.provisioning_templates import ProvisioningTemplates
from .apis.registrationcode import Registrationcode
from .apis.reject_certificate_transfer import RejectCertificateTransfer
from .apis.role_aliases import RoleAliases
from .apis.rules import Rules
from .apis.security_profile_behaviors import SecurityProfileBehaviors
from .apis.security_profiles import SecurityProfiles
from .apis.security_profiles_for_target import SecurityProfilesForTarget
from .apis.service_profiles import ServiceProfiles
from .apis.session import Session
from .apis.shadows import Shadows
from .apis.streams import Streams
from .apis.suitedefinitions import Suitedefinitions
from .apis.suiteruns import Suiteruns
from .apis.tags import Tags
from .apis.target_policies import TargetPolicies
from .apis.tasks import Tasks
from .apis.test_authorization import TestAuthorization
from .apis.thing_groups import ThingGroups
from .apis.thing_registration_tasks import ThingRegistrationTasks
from .apis.thing_types import ThingTypes
from .apis.things import Things
from .apis.transfer_certificate import TransferCertificate
from .apis.untag import Untag
from .apis.v2_logging_level import V2LoggingLevel
from .apis.v2_logging_options import V2LoggingOptions
from .apis.versions import Versions
from .apis.violation_events import ViolationEvents
from .apis.violations import Violations
from .apis.wireless_device_import_task_api import WirelessDeviceImportTaskApi
from .apis.wireless_devices import WirelessDevices
from .apis.wireless_gateway_task_definitions import WirelessGatewayTaskDefinitions
from .apis.wireless_gateways import WirelessGateways
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonIotCoreClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonIotCoreClient(BaseAmazonIotCoreClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonIotCoreClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_IOT_CORE_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def accept_certificate_transfer(self) -> AcceptCertificateTransfer:
        return AcceptCertificateTransfer(self._raw_client, self._server, self._auth)

    @cached_property
    def active_violations(self) -> ActiveViolations:
        return ActiveViolations(self._raw_client, self._server, self._auth)

    @cached_property
    def attached_policies(self) -> AttachedPolicies:
        return AttachedPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def audit(self) -> Audit:
        return Audit(self._raw_client, self._server, self._auth)

    @cached_property
    def authorizer(self) -> Authorizer:
        return Authorizer(self._raw_client, self._server, self._auth)

    @cached_property
    def authorizers(self) -> Authorizers:
        return Authorizers(self._raw_client, self._server, self._auth)

    @cached_property
    def behavior_model_training(self) -> BehaviorModelTraining:
        return BehaviorModelTraining(self._raw_client, self._server, self._auth)

    @cached_property
    def billing_groups(self) -> BillingGroups:
        return BillingGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def cacertificate_api(self) -> CacertificateApi:
        return CacertificateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cacertificates(self) -> Cacertificates:
        return Cacertificates(self._raw_client, self._server, self._auth)

    @cached_property
    def cancel_certificate_transfer(self) -> CancelCertificateTransfer:
        return CancelCertificateTransfer(self._raw_client, self._server, self._auth)

    @cached_property
    def certificate_api(self) -> CertificateApi:
        return CertificateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def certificate_providers(self) -> CertificateProviders:
        return CertificateProviders(self._raw_client, self._server, self._auth)

    @cached_property
    def certificates(self) -> Certificates:
        return Certificates(self._raw_client, self._server, self._auth)

    @cached_property
    def certificates_by_ca(self) -> CertificatesByCa:
        return CertificatesByCa(self._raw_client, self._server, self._auth)

    @cached_property
    def certificates_out_going(self) -> CertificatesOutGoing:
        return CertificatesOutGoing(self._raw_client, self._server, self._auth)

    @cached_property
    def command_executions(self) -> CommandExecutions:
        return CommandExecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def commands(self) -> Commands:
        return Commands(self._raw_client, self._server, self._auth)

    @cached_property
    def confirmdestination(self) -> Confirmdestination:
        return Confirmdestination(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_metric(self) -> CustomMetric:
        return CustomMetric(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_metrics(self) -> CustomMetrics:
        return CustomMetrics(self._raw_client, self._server, self._auth)

    @cached_property
    def data(self) -> Data:
        return Data(self._raw_client, self._server, self._auth)

    @cached_property
    def default_authorizer(self) -> DefaultAuthorizer:
        return DefaultAuthorizer(self._raw_client, self._server, self._auth)

    @cached_property
    def destinations(self) -> Destinations:
        return Destinations(self._raw_client, self._server, self._auth)

    @cached_property
    def detect(self) -> Detect:
        return Detect(self._raw_client, self._server, self._auth)

    @cached_property
    def device_profiles(self) -> DeviceProfiles:
        return DeviceProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def dimensions(self) -> Dimensions:
        return Dimensions(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_configurations(self) -> DomainConfigurations:
        return DomainConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def dynamic_thing_groups(self) -> DynamicThingGroups:
        return DynamicThingGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def effective_policies(self) -> EffectivePolicies:
        return EffectivePolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoint(self) -> Endpoint:
        return Endpoint(self._raw_client, self._server, self._auth)

    @cached_property
    def event_configurations(self) -> EventConfigurations:
        return EventConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def fleet_metric(self) -> FleetMetric:
        return FleetMetric(self._raw_client, self._server, self._auth)

    @cached_property
    def fleet_metrics(self) -> FleetMetrics:
        return FleetMetrics(self._raw_client, self._server, self._auth)

    @cached_property
    def fuota_tasks(self) -> FuotaTasks:
        return FuotaTasks(self._raw_client, self._server, self._auth)

    @cached_property
    def indexing(self) -> Indexing:
        return Indexing(self._raw_client, self._server, self._auth)

    @cached_property
    def indices(self) -> Indices:
        return Indices(self._raw_client, self._server, self._auth)

    @cached_property
    def job_templates(self) -> JobTemplates:
        return JobTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def jobs(self) -> Jobs:
        return Jobs(self._raw_client, self._server, self._auth)

    @cached_property
    def keys_and_certificate(self) -> KeysAndCertificate:
        return KeysAndCertificate(self._raw_client, self._server, self._auth)

    @cached_property
    def log_levels(self) -> LogLevels:
        return LogLevels(self._raw_client, self._server, self._auth)

    @cached_property
    def logging_options_api(self) -> LoggingOptionsApi:
        return LoggingOptionsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_job_templates(self) -> ManagedJobTemplates:
        return ManagedJobTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def metric_values(self) -> MetricValues:
        return MetricValues(self._raw_client, self._server, self._auth)

    @cached_property
    def mitigationactions(self) -> Mitigationactions:
        return Mitigationactions(self._raw_client, self._server, self._auth)

    @cached_property
    def multicast_groups(self) -> MulticastGroups:
        return MulticastGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def network_analyzer_configurations_api(self) -> NetworkAnalyzerConfigurationsApi:
        return NetworkAnalyzerConfigurationsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def ota_updates(self) -> OtaUpdates:
        return OtaUpdates(self._raw_client, self._server, self._auth)

    @cached_property
    def packages(self) -> Packages:
        return Packages(self._raw_client, self._server, self._auth)

    @cached_property
    def partner_accounts(self) -> PartnerAccounts:
        return PartnerAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def policies(self) -> Policies:
        return Policies(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_principals(self) -> PolicyPrincipals:
        return PolicyPrincipals(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_targets(self) -> PolicyTargets:
        return PolicyTargets(self._raw_client, self._server, self._auth)

    @cached_property
    def position_configurations(self) -> PositionConfigurations:
        return PositionConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def principal_policies(self) -> PrincipalPolicies:
        return PrincipalPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def principals(self) -> Principals:
        return Principals(self._raw_client, self._server, self._auth)

    @cached_property
    def provisioning_templates(self) -> ProvisioningTemplates:
        return ProvisioningTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def registrationcode(self) -> Registrationcode:
        return Registrationcode(self._raw_client, self._server, self._auth)

    @cached_property
    def reject_certificate_transfer(self) -> RejectCertificateTransfer:
        return RejectCertificateTransfer(self._raw_client, self._server, self._auth)

    @cached_property
    def role_aliases(self) -> RoleAliases:
        return RoleAliases(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> Rules:
        return Rules(self._raw_client, self._server, self._auth)

    @cached_property
    def security_profile_behaviors(self) -> SecurityProfileBehaviors:
        return SecurityProfileBehaviors(self._raw_client, self._server, self._auth)

    @cached_property
    def security_profiles(self) -> SecurityProfiles:
        return SecurityProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def security_profiles_for_target(self) -> SecurityProfilesForTarget:
        return SecurityProfilesForTarget(self._raw_client, self._server, self._auth)

    @cached_property
    def service_profiles(self) -> ServiceProfiles:
        return ServiceProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def session(self) -> Session:
        return Session(self._raw_client, self._server, self._auth)

    @cached_property
    def shadows(self) -> Shadows:
        return Shadows(self._raw_client, self._server, self._auth)

    @cached_property
    def streams(self) -> Streams:
        return Streams(self._raw_client, self._server, self._auth)

    @cached_property
    def suitedefinitions(self) -> Suitedefinitions:
        return Suitedefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def suiteruns(self) -> Suiteruns:
        return Suiteruns(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def target_policies(self) -> TargetPolicies:
        return TargetPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> Tasks:
        return Tasks(self._raw_client, self._server, self._auth)

    @cached_property
    def test_authorization(self) -> TestAuthorization:
        return TestAuthorization(self._raw_client, self._server, self._auth)

    @cached_property
    def thing_groups(self) -> ThingGroups:
        return ThingGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def thing_registration_tasks(self) -> ThingRegistrationTasks:
        return ThingRegistrationTasks(self._raw_client, self._server, self._auth)

    @cached_property
    def thing_types(self) -> ThingTypes:
        return ThingTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def things(self) -> Things:
        return Things(self._raw_client, self._server, self._auth)

    @cached_property
    def transfer_certificate(self) -> TransferCertificate:
        return TransferCertificate(self._raw_client, self._server, self._auth)

    @cached_property
    def untag(self) -> Untag:
        return Untag(self._raw_client, self._server, self._auth)

    @cached_property
    def v2_logging_level(self) -> V2LoggingLevel:
        return V2LoggingLevel(self._raw_client, self._server, self._auth)

    @cached_property
    def v2_logging_options(self) -> V2LoggingOptions:
        return V2LoggingOptions(self._raw_client, self._server, self._auth)

    @cached_property
    def versions(self) -> Versions:
        return Versions(self._raw_client, self._server, self._auth)

    @cached_property
    def violation_events(self) -> ViolationEvents:
        return ViolationEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def violations(self) -> Violations:
        return Violations(self._raw_client, self._server, self._auth)

    @cached_property
    def wireless_device_import_task_api(self) -> WirelessDeviceImportTaskApi:
        return WirelessDeviceImportTaskApi(self._raw_client, self._server, self._auth)

    @cached_property
    def wireless_devices(self) -> WirelessDevices:
        return WirelessDevices(self._raw_client, self._server, self._auth)

    @cached_property
    def wireless_gateway_task_definitions(self) -> WirelessGatewayTaskDefinitions:
        return WirelessGatewayTaskDefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def wireless_gateways(self) -> WirelessGateways:
        return WirelessGateways(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonIotCoreClient
