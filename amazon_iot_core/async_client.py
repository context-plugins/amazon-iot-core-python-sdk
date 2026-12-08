from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accept_certificate_transfer import AsyncAcceptCertificateTransfer
from .apis.active_violations import AsyncActiveViolations
from .apis.attached_policies import AsyncAttachedPolicies
from .apis.audit import AsyncAudit
from .apis.authorizer import AsyncAuthorizer
from .apis.authorizers import AsyncAuthorizers
from .apis.behavior_model_training import AsyncBehaviorModelTraining
from .apis.billing_groups import AsyncBillingGroups
from .apis.cacertificate_api import AsyncCacertificateApi
from .apis.cacertificates import AsyncCacertificates
from .apis.cancel_certificate_transfer import AsyncCancelCertificateTransfer
from .apis.certificate_api import AsyncCertificateApi
from .apis.certificate_providers import AsyncCertificateProviders
from .apis.certificates import AsyncCertificates
from .apis.certificates_by_ca import AsyncCertificatesByCa
from .apis.certificates_out_going import AsyncCertificatesOutGoing
from .apis.command_executions import AsyncCommandExecutions
from .apis.commands import AsyncCommands
from .apis.confirmdestination import AsyncConfirmdestination
from .apis.custom_metric import AsyncCustomMetric
from .apis.custom_metrics import AsyncCustomMetrics
from .apis.data import AsyncData
from .apis.default_authorizer import AsyncDefaultAuthorizer
from .apis.destinations import AsyncDestinations
from .apis.detect import AsyncDetect
from .apis.device_profiles import AsyncDeviceProfiles
from .apis.dimensions import AsyncDimensions
from .apis.domain_configurations import AsyncDomainConfigurations
from .apis.dynamic_thing_groups import AsyncDynamicThingGroups
from .apis.effective_policies import AsyncEffectivePolicies
from .apis.endpoint import AsyncEndpoint
from .apis.event_configurations import AsyncEventConfigurations
from .apis.fleet_metric import AsyncFleetMetric
from .apis.fleet_metrics import AsyncFleetMetrics
from .apis.fuota_tasks import AsyncFuotaTasks
from .apis.indexing import AsyncIndexing
from .apis.indices import AsyncIndices
from .apis.job_templates import AsyncJobTemplates
from .apis.jobs import AsyncJobs
from .apis.keys_and_certificate import AsyncKeysAndCertificate
from .apis.log_levels import AsyncLogLevels
from .apis.logging_options_api import AsyncLoggingOptionsApi
from .apis.managed_job_templates import AsyncManagedJobTemplates
from .apis.metric_values import AsyncMetricValues
from .apis.mitigationactions import AsyncMitigationactions
from .apis.multicast_groups import AsyncMulticastGroups
from .apis.network_analyzer_configurations_api import AsyncNetworkAnalyzerConfigurationsApi
from .apis.operations import AsyncOperations
from .apis.ota_updates import AsyncOtaUpdates
from .apis.packages import AsyncPackages
from .apis.partner_accounts import AsyncPartnerAccounts
from .apis.policies import AsyncPolicies
from .apis.policy_principals import AsyncPolicyPrincipals
from .apis.policy_targets import AsyncPolicyTargets
from .apis.position_configurations import AsyncPositionConfigurations
from .apis.principal_policies import AsyncPrincipalPolicies
from .apis.principals import AsyncPrincipals
from .apis.provisioning_templates import AsyncProvisioningTemplates
from .apis.registrationcode import AsyncRegistrationcode
from .apis.reject_certificate_transfer import AsyncRejectCertificateTransfer
from .apis.role_aliases import AsyncRoleAliases
from .apis.rules import AsyncRules
from .apis.security_profile_behaviors import AsyncSecurityProfileBehaviors
from .apis.security_profiles import AsyncSecurityProfiles
from .apis.security_profiles_for_target import AsyncSecurityProfilesForTarget
from .apis.service_profiles import AsyncServiceProfiles
from .apis.session import AsyncSession
from .apis.shadows import AsyncShadows
from .apis.streams import AsyncStreams
from .apis.suitedefinitions import AsyncSuitedefinitions
from .apis.suiteruns import AsyncSuiteruns
from .apis.tags import AsyncTags
from .apis.target_policies import AsyncTargetPolicies
from .apis.tasks import AsyncTasks
from .apis.test_authorization import AsyncTestAuthorization
from .apis.thing_groups import AsyncThingGroups
from .apis.thing_registration_tasks import AsyncThingRegistrationTasks
from .apis.thing_types import AsyncThingTypes
from .apis.things import AsyncThings
from .apis.transfer_certificate import AsyncTransferCertificate
from .apis.untag import AsyncUntag
from .apis.v2_logging_level import AsyncV2LoggingLevel
from .apis.v2_logging_options import AsyncV2LoggingOptions
from .apis.versions import AsyncVersions
from .apis.violation_events import AsyncViolationEvents
from .apis.violations import AsyncViolations
from .apis.wireless_device_import_task_api import AsyncWirelessDeviceImportTaskApi
from .apis.wireless_devices import AsyncWirelessDevices
from .apis.wireless_gateway_task_definitions import AsyncWirelessGatewayTaskDefinitions
from .apis.wireless_gateways import AsyncWirelessGateways
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonIotCoreClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonIotCoreClient(BaseAmazonIotCoreClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def accept_certificate_transfer(self) -> AsyncAcceptCertificateTransfer:
        return AsyncAcceptCertificateTransfer(self._raw_client, self._server, self._auth)

    @cached_property
    def active_violations(self) -> AsyncActiveViolations:
        return AsyncActiveViolations(self._raw_client, self._server, self._auth)

    @cached_property
    def attached_policies(self) -> AsyncAttachedPolicies:
        return AsyncAttachedPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def audit(self) -> AsyncAudit:
        return AsyncAudit(self._raw_client, self._server, self._auth)

    @cached_property
    def authorizer(self) -> AsyncAuthorizer:
        return AsyncAuthorizer(self._raw_client, self._server, self._auth)

    @cached_property
    def authorizers(self) -> AsyncAuthorizers:
        return AsyncAuthorizers(self._raw_client, self._server, self._auth)

    @cached_property
    def behavior_model_training(self) -> AsyncBehaviorModelTraining:
        return AsyncBehaviorModelTraining(self._raw_client, self._server, self._auth)

    @cached_property
    def billing_groups(self) -> AsyncBillingGroups:
        return AsyncBillingGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def cacertificate_api(self) -> AsyncCacertificateApi:
        return AsyncCacertificateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cacertificates(self) -> AsyncCacertificates:
        return AsyncCacertificates(self._raw_client, self._server, self._auth)

    @cached_property
    def cancel_certificate_transfer(self) -> AsyncCancelCertificateTransfer:
        return AsyncCancelCertificateTransfer(self._raw_client, self._server, self._auth)

    @cached_property
    def certificate_api(self) -> AsyncCertificateApi:
        return AsyncCertificateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def certificate_providers(self) -> AsyncCertificateProviders:
        return AsyncCertificateProviders(self._raw_client, self._server, self._auth)

    @cached_property
    def certificates(self) -> AsyncCertificates:
        return AsyncCertificates(self._raw_client, self._server, self._auth)

    @cached_property
    def certificates_by_ca(self) -> AsyncCertificatesByCa:
        return AsyncCertificatesByCa(self._raw_client, self._server, self._auth)

    @cached_property
    def certificates_out_going(self) -> AsyncCertificatesOutGoing:
        return AsyncCertificatesOutGoing(self._raw_client, self._server, self._auth)

    @cached_property
    def command_executions(self) -> AsyncCommandExecutions:
        return AsyncCommandExecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def commands(self) -> AsyncCommands:
        return AsyncCommands(self._raw_client, self._server, self._auth)

    @cached_property
    def confirmdestination(self) -> AsyncConfirmdestination:
        return AsyncConfirmdestination(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_metric(self) -> AsyncCustomMetric:
        return AsyncCustomMetric(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_metrics(self) -> AsyncCustomMetrics:
        return AsyncCustomMetrics(self._raw_client, self._server, self._auth)

    @cached_property
    def data(self) -> AsyncData:
        return AsyncData(self._raw_client, self._server, self._auth)

    @cached_property
    def default_authorizer(self) -> AsyncDefaultAuthorizer:
        return AsyncDefaultAuthorizer(self._raw_client, self._server, self._auth)

    @cached_property
    def destinations(self) -> AsyncDestinations:
        return AsyncDestinations(self._raw_client, self._server, self._auth)

    @cached_property
    def detect(self) -> AsyncDetect:
        return AsyncDetect(self._raw_client, self._server, self._auth)

    @cached_property
    def device_profiles(self) -> AsyncDeviceProfiles:
        return AsyncDeviceProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def dimensions(self) -> AsyncDimensions:
        return AsyncDimensions(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_configurations(self) -> AsyncDomainConfigurations:
        return AsyncDomainConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def dynamic_thing_groups(self) -> AsyncDynamicThingGroups:
        return AsyncDynamicThingGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def effective_policies(self) -> AsyncEffectivePolicies:
        return AsyncEffectivePolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoint(self) -> AsyncEndpoint:
        return AsyncEndpoint(self._raw_client, self._server, self._auth)

    @cached_property
    def event_configurations(self) -> AsyncEventConfigurations:
        return AsyncEventConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def fleet_metric(self) -> AsyncFleetMetric:
        return AsyncFleetMetric(self._raw_client, self._server, self._auth)

    @cached_property
    def fleet_metrics(self) -> AsyncFleetMetrics:
        return AsyncFleetMetrics(self._raw_client, self._server, self._auth)

    @cached_property
    def fuota_tasks(self) -> AsyncFuotaTasks:
        return AsyncFuotaTasks(self._raw_client, self._server, self._auth)

    @cached_property
    def indexing(self) -> AsyncIndexing:
        return AsyncIndexing(self._raw_client, self._server, self._auth)

    @cached_property
    def indices(self) -> AsyncIndices:
        return AsyncIndices(self._raw_client, self._server, self._auth)

    @cached_property
    def job_templates(self) -> AsyncJobTemplates:
        return AsyncJobTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def jobs(self) -> AsyncJobs:
        return AsyncJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def keys_and_certificate(self) -> AsyncKeysAndCertificate:
        return AsyncKeysAndCertificate(self._raw_client, self._server, self._auth)

    @cached_property
    def log_levels(self) -> AsyncLogLevels:
        return AsyncLogLevels(self._raw_client, self._server, self._auth)

    @cached_property
    def logging_options_api(self) -> AsyncLoggingOptionsApi:
        return AsyncLoggingOptionsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_job_templates(self) -> AsyncManagedJobTemplates:
        return AsyncManagedJobTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def metric_values(self) -> AsyncMetricValues:
        return AsyncMetricValues(self._raw_client, self._server, self._auth)

    @cached_property
    def mitigationactions(self) -> AsyncMitigationactions:
        return AsyncMitigationactions(self._raw_client, self._server, self._auth)

    @cached_property
    def multicast_groups(self) -> AsyncMulticastGroups:
        return AsyncMulticastGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def network_analyzer_configurations_api(self) -> AsyncNetworkAnalyzerConfigurationsApi:
        return AsyncNetworkAnalyzerConfigurationsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def ota_updates(self) -> AsyncOtaUpdates:
        return AsyncOtaUpdates(self._raw_client, self._server, self._auth)

    @cached_property
    def packages(self) -> AsyncPackages:
        return AsyncPackages(self._raw_client, self._server, self._auth)

    @cached_property
    def partner_accounts(self) -> AsyncPartnerAccounts:
        return AsyncPartnerAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def policies(self) -> AsyncPolicies:
        return AsyncPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_principals(self) -> AsyncPolicyPrincipals:
        return AsyncPolicyPrincipals(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_targets(self) -> AsyncPolicyTargets:
        return AsyncPolicyTargets(self._raw_client, self._server, self._auth)

    @cached_property
    def position_configurations(self) -> AsyncPositionConfigurations:
        return AsyncPositionConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def principal_policies(self) -> AsyncPrincipalPolicies:
        return AsyncPrincipalPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def principals(self) -> AsyncPrincipals:
        return AsyncPrincipals(self._raw_client, self._server, self._auth)

    @cached_property
    def provisioning_templates(self) -> AsyncProvisioningTemplates:
        return AsyncProvisioningTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def registrationcode(self) -> AsyncRegistrationcode:
        return AsyncRegistrationcode(self._raw_client, self._server, self._auth)

    @cached_property
    def reject_certificate_transfer(self) -> AsyncRejectCertificateTransfer:
        return AsyncRejectCertificateTransfer(self._raw_client, self._server, self._auth)

    @cached_property
    def role_aliases(self) -> AsyncRoleAliases:
        return AsyncRoleAliases(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> AsyncRules:
        return AsyncRules(self._raw_client, self._server, self._auth)

    @cached_property
    def security_profile_behaviors(self) -> AsyncSecurityProfileBehaviors:
        return AsyncSecurityProfileBehaviors(self._raw_client, self._server, self._auth)

    @cached_property
    def security_profiles(self) -> AsyncSecurityProfiles:
        return AsyncSecurityProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def security_profiles_for_target(self) -> AsyncSecurityProfilesForTarget:
        return AsyncSecurityProfilesForTarget(self._raw_client, self._server, self._auth)

    @cached_property
    def service_profiles(self) -> AsyncServiceProfiles:
        return AsyncServiceProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def session(self) -> AsyncSession:
        return AsyncSession(self._raw_client, self._server, self._auth)

    @cached_property
    def shadows(self) -> AsyncShadows:
        return AsyncShadows(self._raw_client, self._server, self._auth)

    @cached_property
    def streams(self) -> AsyncStreams:
        return AsyncStreams(self._raw_client, self._server, self._auth)

    @cached_property
    def suitedefinitions(self) -> AsyncSuitedefinitions:
        return AsyncSuitedefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def suiteruns(self) -> AsyncSuiteruns:
        return AsyncSuiteruns(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def target_policies(self) -> AsyncTargetPolicies:
        return AsyncTargetPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> AsyncTasks:
        return AsyncTasks(self._raw_client, self._server, self._auth)

    @cached_property
    def test_authorization(self) -> AsyncTestAuthorization:
        return AsyncTestAuthorization(self._raw_client, self._server, self._auth)

    @cached_property
    def thing_groups(self) -> AsyncThingGroups:
        return AsyncThingGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def thing_registration_tasks(self) -> AsyncThingRegistrationTasks:
        return AsyncThingRegistrationTasks(self._raw_client, self._server, self._auth)

    @cached_property
    def thing_types(self) -> AsyncThingTypes:
        return AsyncThingTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def things(self) -> AsyncThings:
        return AsyncThings(self._raw_client, self._server, self._auth)

    @cached_property
    def transfer_certificate(self) -> AsyncTransferCertificate:
        return AsyncTransferCertificate(self._raw_client, self._server, self._auth)

    @cached_property
    def untag(self) -> AsyncUntag:
        return AsyncUntag(self._raw_client, self._server, self._auth)

    @cached_property
    def v2_logging_level(self) -> AsyncV2LoggingLevel:
        return AsyncV2LoggingLevel(self._raw_client, self._server, self._auth)

    @cached_property
    def v2_logging_options(self) -> AsyncV2LoggingOptions:
        return AsyncV2LoggingOptions(self._raw_client, self._server, self._auth)

    @cached_property
    def versions(self) -> AsyncVersions:
        return AsyncVersions(self._raw_client, self._server, self._auth)

    @cached_property
    def violation_events(self) -> AsyncViolationEvents:
        return AsyncViolationEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def violations(self) -> AsyncViolations:
        return AsyncViolations(self._raw_client, self._server, self._auth)

    @cached_property
    def wireless_device_import_task_api(self) -> AsyncWirelessDeviceImportTaskApi:
        return AsyncWirelessDeviceImportTaskApi(self._raw_client, self._server, self._auth)

    @cached_property
    def wireless_devices(self) -> AsyncWirelessDevices:
        return AsyncWirelessDevices(self._raw_client, self._server, self._auth)

    @cached_property
    def wireless_gateway_task_definitions(self) -> AsyncWirelessGatewayTaskDefinitions:
        return AsyncWirelessGatewayTaskDefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def wireless_gateways(self) -> AsyncWirelessGateways:
        return AsyncWirelessGateways(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonIotCoreClient
