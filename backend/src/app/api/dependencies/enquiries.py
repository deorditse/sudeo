from fastapi import Request

from app.use_cases.enquiries.submit import SubmitEnquiry


def get_submit_enquiry(request: Request) -> SubmitEnquiry:
    return request.app.state.enquiries
